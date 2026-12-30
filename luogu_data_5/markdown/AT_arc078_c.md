# AT_arc078_c [ARC078E] Awkward Response

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc078_c

## 题目描述

**这是一道交互题。**

Snuke 有一个整数 $n \ (1 \le n \le 10^9)$，你可以用 ```? x```（$1 \le x \le 10^{18}$）向她提问。当 Snuke 收到提问时，她只有在满足下面两个条件之一的时候会回答 ```Y```，其他时候都会回答 ```N```。

- $x\le n$ 且 $\mathrm{str}(x)\le\mathrm{str}(n)$。
- $x\gt n$ 且 $\mathrm{str}(x)\gt\mathrm{str}(n)$。

这里 $\mathrm{str}(n)$ 表示 $n$（无前导 0）的十进制表示字符串，字符串的比较按字典序进行。$\mathrm{str}(111111111) \lt \mathrm{str}(9)$。

## 交互格式

当你需要提问时，输出一行 ```? x```，其中 $x$ 为一个 $1$ 到 $10^{18}$ 之间的整数，表示你询问的数字。在这之后，你需要读入一个表示答案的字符，只可能为 ```Y``` 或 ```N```。

当你已经知道 Snuke 的数字时，输出一行 ```! n```，其中 $n$ 为你的答案。这不计入询问次数。

你需要在 $64$ 次询问之内得到答案。

## 提示

- 每一次输出后需要换行并清空缓冲区，否则你可能得到 TLE。可以使用以下方法刷新输出：
  - C++：`fflush(stdout)` 或 `cout.flush()`；
  - Java：`System.out.flush()`；
  - Pascal：`flush(output)`；
  - Python：`stdout.flush()`；
  - 其他语言请参考相关文档。
- 输出答案之后，你应该立刻结束程序，否则交互库的行为未定义。
- 如果你的输出无效或者错误，交互库的行为未定义，它并不一定给出 WA 。

Translated by @[Grammar_hbw](/user/856004)。

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解 AT2656 【Awkward Response】

- 作者：yqbylty（UID 43012）
- 发布时间：2019-04-15 11:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/an0muzq0

### 解题思路：

首先我们考虑确定数字$N$的位数，怎么确定数字$N$的位数呢，我们定义一个最大值$10^9$，然后一位一位删减，因为交互库返回$Y$要满足值的大小关系和字典序大小关系要相同，所以当交互库返回$Y$的时候，我们就确定下来$N$的位数了。

然后怎么确定$N​$的具体值呢？二分答案就好了。

#### Code：

```cpp
/*Program from Luvwgyx*/
#include<cstdio>
#include<cstring>
#include<algorithm>
#define ll long long
using namespace std;
char s[10];
int read(){
    int x=0,f=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){x=x*10+ch-'0';ch=getchar();}
    return x*f;
}
void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x>9)print(x/10);
    putchar(x%10+'0');
}
void write(int x){print(x);puts("");}
void query(ll  x){printf("? %lld\n",x);fflush(stdout);scanf("%s",s);}
int main(){
    int x=1e9;query(x);
    if(s[0]=='Y'){
        for(int i=9;i;i--){
            query(x-1);
            if(s[0]=='N')break;
            x/=10;
        }printf("! %d\n",x);
        return 0;
    }//特判类似10000这种情况
    for(int i=9;i;i--){
        x/=10;query(x);
        if (s[0]=='Y')break;
    }int l=x+1,r=x*10-1,ans;
    while(l<=r){
        ll mid=(l+r)>>1;query(mid*10);
        if(s[0]=='Y')r=mid-1,ans=mid;
        else l=mid+1;
    }printf("! %d\n",ans);
    return 0;
}
```

---

### 题解 2：AT2656 [ARC078C] Awkward Response 题解

- 作者：SunsetSamsara（UID 228486）
- 发布时间：2022-06-24 14:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v3ctnr4n

## 题意

给定一个数字 $N$，要你通过若干次询问得到 $N$。

每次可以询问一个数字 $x$，会得到：

+ 当 $x \leqslant N$ 时，返回 $str(x) \leqslant str(N)$
+ 当 $x > N$ 时，返回 $str(x) > str(N)$

其中 $str(x)$ 表示 $x$ 转化为字符串。

## 分析

可以发现，要先确定数字的位数才能快速地找到这个数。我们发现，数据范围满足 $N \leqslant 10^9$，于是我们就从 $10^9$ 开始，答案为 $Y$ 时排除 $10^x$ 的情况（特判，询问 $99..9$ 类型的数判断位数找到结果），就可以用查询 $10^9, 10^9,...,1$ 的方式找到这个数的位数了。

得到位数，意味着我们得到了这个数的上限和下限。接下来进行二分。这时，我们需要的从数大小变成了数的字典序大小（因为位数相同）。但是，这个大小的条件严重地影响了我们确定这个数。于是，我们需要让大小关系定下来，而不影响字典序。

不难发现，上限一定比下限的 $10$ 倍小，而 $str(A)$ 与 $str(B)$ 的字典序关系和 $str(10^x A)$ 与 $str(10^x B)$ 的字典序关系是一样的。于是，我们就可以通过查询 $str(10x)$ 的方法进行二分了。

## 代码

```cpp
#include <stdio.h>
#define lld long long
char s[100010];
void query(lld x){printf("? %lld\n",x);fflush(stdout);scanf("%s",s);} // 题目的自带询问 API 
int main() {
	int res = 1e9; // 从上限 10^9 开始 
	query(res);
	if (s[0] == 'Y') { // 特判 
		for (int i = 9; i; -- i) {
			query(res - 1); // 通过询问 999...9 类型的数确定 10^x 
			if (s[0] == 'N') break;
			res /= 10;
		}
		printf("! %d\n", res);
	} else {
		for (int i = 9; i; -- i) {
			res /= 10, query(res); // 确定位数 
			if (s[0] == 'Y') break;
		}
		int l = res + 1, r = res * 10 - 1, ans, mid;
		for (; l <= r; ) { //二分 
			mid = (l + r) >> 1;
			query(mid * 10ll); // 乘上 10，不改变字典序关系 
			if (s[0] == 'N') l = mid + 1;
			else r = mid - 1, ans = mid;
		}
		printf("! %d\n", ans);
	}
}
```

---

### 题解 3：题解：AT_arc078_c [ARC078E] Awkward Response

- 作者：hh弟中弟（UID 366639）
- 发布时间：2025-01-14 11:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0k0vzx9t

首先肯定要知道这个数有多少位，可以问 $10^k$ 来解决，对于 $k>\lg n$，必有询问 $10^k$ 返回 $\text{N}$，否则有 $n=10^x$，对于这种特殊情况，可以问 $2\times 10^k$ 来解决，对于 $k<\lg n$，必有询问 $2\times 10^k$ 返回 $\text{N}$，否则 $n=1$。\
判完这种特殊情况后考虑从高到低确认 $n$ 的每一位，设 $ans$ 表示已经确定的数，那么肯定是要问与 $n$ 位数不同的数，否则一定会返回 $\text{Y}$，考虑询问 $10(ans+x\times 10^k)+10^{k+1}-1$，前面的字典序相同，后面所有数都为 $9$，这时如果返回 $\text{N}$ 则表示询问的这一位小于 $n$ 的这一位，可以通过二分得出这一位的数，如果没有合法的，则说明这一位是 $0$。\
总次数不会超过 $60$ 次。\
[record](https://atcoder.jp/contests/arc078/submissions/61670218)

---

### 题解 4：AT_arc078_c [ARC078E] Awkward Response 题解

- 作者：skyskyCCC（UID 541739）
- 发布时间：2023-12-09 14:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xw8c3gep

## 前言。
远古 ARC 题选做。这是一道神神奇奇的交互题。
## 分析。
只让询问 $64$ 次，如果我们直接询问然后去判断，显然对于绝大部分的数据都会被卡掉。所以我们需要去考虑缩小范围。仔细思考一下发现，我们可以先把这个数的位数确定下来，字典序显然构造一下就可以完成。

所以我们先一通询问确定位数，因为数据范围的限定，所以显然我们询问不了几次，所以还剩下许多的询问次数。考虑从 $1$ 开始往后一直加 $0$ 直到返回 $N$ 了说明位数超了，因为对于序列 $10000\ldots$ 来说，它一直是字典序最小的，所以如果字典序和数字顺序不匹配说明字典序小了而数字顺序大了。那么如果位数确定了，则就在这个位数的这些一定的数中找就行了。显然我们可以知道我们询问的数和 $N$ 的大小关系，这显然就是二分答案。考虑如果在中间值后面加个 $0$ 那么这个数的字典序，这时就是数字的顺序。而实际的中间值乘 $10$ 的数字顺序肯定是大于，所以通过这个判断就可以找到数字的大小关系，如何一步步缩小数据范围，然后找到答案。显然我们二分的过程，在极限数据下对于 $64$ 仍是可以完成的。

但是事实上，如果这个数字是 $1000\ldots$ 的话，我们因为将它作为的一个输入条件，所以会得出错误答案，所以还需要特判一下。

代码如下，仅供参考：
```
#include<iostream>
#include<algorithm>
#include<cmath>
#include<cstdio>
using namespace std;
long long x=1;
long long l,r,mid,ans;
char ch[10];
bool ask(long long x){
    cout<<"? "<<x<<"\n";
    cin>>ch;
    if(ch[0]=='Y'){
    	return 1;
	}
	else return 0;
}
int main(){
    if(ask(1e9)){
        x=1e9;
        for (int i=9;i>=1;i--){
            if(!ask(x-1)){
                break;
            }
            x/=10;
        }
        cout<<"! "<<x<<"\n";
        return 0;
    }
    while(ask(x)){
        x*=10;
    }
    x/=10;
    l=x;
	r=x*10-1;
    while(l<=r){
        mid=(l+r)>>1;
        if(ask(mid*10)){
            r=mid-1;
            ans=mid;
        }
		else{
            l=mid+1;
        }
    }
    cout<<"! "<<ans<<"\n";
    return 0;
}
```
## 后记。
大家如有疑问，可以在评论区提出，我会尽力解答的。

---

