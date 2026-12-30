# AT_arc155_c [ARC155C] Even Sum Triplet

- 难度：提高+/省选−（difficulty=5）
- 标签：分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc155_c

## 题目描述

给定两个长度为 $N$ 的整数序列 $A=(A_1,\ A_2,\ \dots,\ A_N)$ 和 $B=(B_1,\ B_2,\ \dots,\ B_N)$。

你可以进行任意次如下操作：

- 选择一个整数 $i\ (1\leq i\leq N-2)$，使得 $A_i+A_{i+1}+A_{i+2}$ 是偶数。然后将 $A_i,\ A_{i+1},\ A_{i+2}$ 按任意顺序重新排列。

请判断是否可以通过若干次操作使 $A$ 变为 $B$。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$ $B_1$ $B_2$ $\dots$ $B_N$

## 输出格式

如果可以将 $A$ 变为 $B$，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
5
1 2 3 4 5
3 1 2 4 5
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
5
1 2 4 6 5
5 1 4 2 6
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
9
2 10 4 3 6 2 6 8 5
2 4 10 3 8 6 6 2 5
```

### 样例输出 #3

```text
Yes
```

## 提示

### 限制条件

- $3\leq N\leq 2\times 10^5$
- $1\leq A_i,\ B_i\leq 2\times 10^5$
- 所有输入的值均为整数

### 样例解释 1

$A_1+A_2+A_3=1+2+3=6$ 是偶数，因此可以选择 $i=1$ 进行操作。选择 $i=1$ 并将 $A_1,\ A_2,\ A_3$ 重新排列为 $A_3,\ A_1,\ A_2$，则 $A$ 变为 $(3,\ 1,\ 2,\ 4,\ 5)$。通过此操作可以使 $A$ 变为 $B$，因此输出 `Yes`。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解 [ARC155C] Even Sum Triplet

- 作者：Leasier（UID 201007）
- 发布时间：2023-02-01 10:13
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/8hkndty1

满足条件的情况仅有两种：

- $A_i, A_{i + 1}, A_{i + 2}$ 中恰好有一个偶数。
- $A_i, A_{i + 1}, A_{i + 2}$ 全是偶数。

对于第二种情况，随便操作都不影响其他部分是否可以操作，所以你咋搞都可以。

现在开始分类讨论：

1. 无法进行第一种操作

此时我们可以对每个极长全偶连续段进行排序。

2. 可以进行第一种操作

此时我们可以将那个偶数的位置随便移动。考虑把偶数和奇数分开，此时我们可以随便排列所有奇数，但必须出现至少三个偶数才能改变偶数间的相对顺序。

不难发现这个过程是可逆的，于是我们对 $A, B$ 分别进行上述变换并判断变换后是否相同即可。时间复杂度为 $O(n \log n)$。

代码：
```cpp
#include <iostream>
#include <algorithm>

using namespace std;

typedef long long ll;

int a[200007], b[200007], cnt[7], val[7][200007];

inline void transform(int a[], int n){
	bool flag = false;
	for (int i = 1; i + 2 <= n; i++){
		if (a[i] % 2 + a[i + 1] % 2 + a[i + 2] % 2 == 2){
			flag = true;
			break;
		}
	}
	if (!flag){
		for (int i = 1; i <= n; i++){
			int pos = i;
			while (pos <= n && a[pos] % 2 == 0) pos++;
			if (pos - i >= 3) sort(a + i, a + pos);
			i = pos;
		}
	} else {
		int cur = 0;
		cnt[0] = cnt[1] = 0;
		for (int i = 1; i <= n; i++){
			int type = a[i] % 2;
			val[type][++cnt[type]] = a[i];
		}
		for (int i = 0; i <= 1; i++){
			for (int j = 1; j <= cnt[i]; j++){
				a[++cur] = val[i][j];
			}
		}
		sort(a + cnt[0] + 1, a + n + 1);
		if (cnt[0] >= 3) sort(a + 1, a + cnt[0] + 1);
	}
}

int main(){
	int n;
	cin >> n;
	for (int i = 1; i <= n; i++){
		cin >> a[i];
	}
	for (int i = 1; i <= n; i++){
		cin >> b[i];
	}
	transform(a, n);
	transform(b, n);
	for (int i = 1; i <= n; i++){
		if (a[i] != b[i]){
			cout << "No";
			return 0;
		}
	}
	cout << "Yes";
	return 0;
}
```

---

### 题解 2：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：Milim（UID 964876）
- 发布时间：2025-11-14 09:28
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/jicukbwe

为什么我场上敲了 20mins 的用来拼部分分的假算竟然是正解？！

## 题意

每次操作可以任选三个相邻的数，如果他们的和是偶数那么就可以重排这三个数的位置。问给定一个原序列和目标序列，能否通过若干次操作将原序列变为目标序列。

## 思路

首先先把两个序列数值集合不同的情况判掉（注意这里是可重集）。

然后我们讨论一下三个数的奇偶，发现只有当三个数都为偶数或者一个数为偶数且两个数为奇数的时候才能交换。

然后我们发现重排完之后还可以排回去，所以操作是可逆的，于是我们可以对两个序列同时操作，只要能在同时操作时能操作成一样的，就一定能在只操作一个序列时操作成一样的。

这时候我们又发现序列全是奇数和全是偶数的就很好处理了。全是奇数的话进行不了任何操作，直接判是否相同。如果全是偶数就直接排序，但是注意了如果序列长度只有 $2$ 的话就只能直接判是否相同。

考虑剩下还有什么情况。我们发现，如果对于任意两个奇数之间的距离都 $\ge 3$ 的话，那么每个奇数都动不了，只有两个奇数之间的偶数可以重排，于是我们考虑把两个序列的任意两个相邻奇数之间的偶数都排序判断相同就好了。但是像上面那种情况一样，如果两个奇数之间只有两个偶数的话，他们就不能重排。

最剩下一种情况，存在两个奇数他们之间的距离 $\le 2$，这是我们发现整个序列都可以重拍了，于是我们把连个序列都排序就过了。

但是还是那个特殊情况，考虑一下这组数据：

```qwq
5
1 4 5 2 3
3 2 1 4 5
```

手模一下发现，这是无解的。

没错，如果序列中只有两个偶数，那么它们无论如何都交换不了位置。因为你要交换这两个偶数，那么操作选中的相邻的三个数中就必然有这两个偶数，但是我们知道：

>只有当三个数都为偶数或者一个数为偶数且两个数为奇数的时候才能交换。

显然这不能用第二种交换，那么就需要再来一个偶数，但是整个序列只有两个偶数啊！所以，在这种情况下两者偶数的位置不能交换，剩下的相信聪明的大家都知道该怎么做了。

## 代码

~~不给，分讨就要自己写！~~

```c++
//by be_RISK uid:964876
#include<bits/stdc++.h>
using namespace std;
/*
快读快写不给
*/
namespace Rimuru{
    const int N=2e5+5;
    int n;
    int a[N],b[N];
    bool f1,f2,f3;
    void Main(int T=0){
        f1=1;
        f2=f3=0;
        n=read();
        for(int i=1;i<=n;i++){
            a[i]=read();
            f1&=a[i]&1;
            if(i>=3)f2|=((a[i]&1)+(a[i-1]&1)+(a[i-2]&1)>1);
        }
        for(int i=1;i<=n;i++){
            b[i]=read();
            if(i>=3)f3|=((b[i]&1)+(b[i-1]&1)+(b[i-2]&1)>1);
        }
        if(f1){
            for(int i=1;i<=n;i++)if(a[i]^b[i])return puts("No"),void();
            puts("Yes");
            return;
        }
        if(f2&&f3){
            int cnt=0;
            for(int i=1;i<=n;i++)cnt+=!(a[i]&1);
            if(cnt^2){
                sort(a+1,a+1+n);
                sort(b+1,b+1+n);
                for(int i=1;i<=n;i++)if(a[i]^b[i])return puts("No"),void();
                puts("Yes");
                return;
            }else{
                int x=0,y=0;
                for(int i=1;i<=n;i++){
                    if(a[i]%2==0){
                        if(!x)x=a[i];
                        else y=a[i];
                    }
                }
                int xx=0,yy=0;
                for(int i=1;i<=n;i++){
                    if(b[i]%2==0){
                        if(!xx)xx=b[i];
                        else yy=b[i];
                    }
                }
                if(x==xx&&y==yy){
                    sort(a+1,a+1+n);
                    sort(b+1,b+1+n);
                    for(int i=1;i<=n;i++)if(a[i]^b[i])return puts("No"),void();
                    puts("Yes");
                }else puts("No");
                return ;
            }
        }else{
            int la=0;
            for(int i=1;i<=n;i++){
                if(a[i]&1){
                    if(la+3<=i-1)sort(a+la+1,a+i);
                    if(la+3<=i-1)sort(b+la+1,b+i);
                    la=i;
                }
            }
            if(la+3<=n)sort(a+la+1,a+1+n);
            if(la+3<=n)sort(b+la+1,b+1+n);
            for(int i=1;i<=n;i++)if(a[i]^b[i])return puts("No"),void();
            puts("Yes");
        }
    }
    void dio(int T=1){
        for(int i=1;i<=T;i++)Main();
    }
}
signed main(){return Rimuru::dio(),0;}
```

---

### 题解 3：[ARC155C] Even Sum Triplet 题解

- 作者：teylnol_evteyl（UID 636142）
- 发布时间：2023-06-08 12:19
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/oke28m50

一道大分类讨论。

如果有一个可以交换的段包含奇数，那么你可以把所有奇数移到最左边并任意调整相对顺序，然后回到任意一种有一个可以交换的段包含奇数的状态。这种情况，如果偶数的数量为 $2$，这两个偶数是不能交换相对位置的，有至少 $3$ 个偶数就能交换偶数间相对位置。所以只需要判断 $a$ 和 $b$ 中的数是否相同以及两个偶数的相对位置即可。

如果没有一个可以交换的段包含奇数，则所有奇数都不能移动，同时奇数把整个序列分成几段，每一段中如果只有 $2$ 个偶数，那不能移动；如果有至少 $3$ 个偶数，那么块内的偶数是可以移动的。所以要判断 $a$ 是奇数的位置和 $b$ 是否相同，然后在每一段内判断 $a$ 和 $b$ 中的数是否相同以及两个偶数的段是否位置对应相同。

```
#include <bits/stdc++.h>

using namespace std;

const int N = 2e5 + 5;

int n, a[N], b[N];
int cnt[N];

bool check(int l, int r)
{
	if(l > r) return false;
	if(l == r && a[l] == a[r]) return false;
	if(r - l == 1)
	{
		if(a[l] == b[l] && a[r] == b[r]) return false;
		else return true;
	}
	for(int i = l; i <= r; i ++ ) cnt[a[i]] ++ ;
	for(int i = l; i <= r; i ++ )
	{
		if(!cnt[b[i]]) return true;
		cnt[b[i]] -- ;
	}
	return false;
}

int main()
{
	scanf("%d", &n);
	for(int i = 1; i <= n; i ++ ) scanf("%d", &a[i]);
	for(int i = 1; i <= n; i ++ ) scanf("%d", &b[i]);
	
	bool flag = true;
	for(int i = 1; i <= n - 2; i ++ )
		if((a[i] + a[i + 1] + a[i + 2]) % 2 == 0 && (a[i] % 2 || a[i + 1] % 2))
			flag = false;
	
	if(flag)
	{
		for(int i = 1; i <= n; i ++ )
			if(a[i] % 2 && a[i] != b[i])
			{
				puts("No");
				return 0;
			}
		int l = 1;
		for(int i = 1; i <= n; i ++ )
			if(a[i] % 2)
			{
				if(check(l, i - 1))
				{
					puts("No");
					return 0;
				}
				l = i + 1;
			}
		if(check(l, n)) puts("No");
		else puts("Yes");
	}
	else
	{
		if(check(1, n)) puts("No");
		else
		{
			bool flag = true;
			for(int i = 1; i <= n - 2; i ++ )
				if((b[i] + b[i + 1] + b[i + 2]) % 2 == 0 && (b[i] % 2 || b[i + 1] % 2))
					flag = false;
			if(flag) puts("No");
			else
			{
				int oc = 0;
				for(int i = 1; i <= n; i ++ )
					if(a[i] % 2 == 0)
						oc ++ ;
				if(oc != 2) puts("Yes");
				else
				{
					int fo;
					for(int i = 1; i <= n; i ++ )
						if(a[i] % 2 == 0)
						{
							fo = a[i];
							break;
						}
					for(int i = 1; i <= n; i ++ )
						if(b[i] % 2 == 0)
						{
							if(b[i] == fo) puts("Yes");
							else puts("No");
							return 0;
						}
				}
			}
		}
	}
	return 0;
}
```

---

### 题解 4：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：tssys（UID 541368）
- 发布时间：2025-11-18 10:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/n2t246qs

这题和意外的 ICPC 武汉站的 E 题很像？

## 题意
你有一个初始序列 $a$，你可以进行若干次操作，每次操作可以将任意连续的三个数且其加起来之和为偶数随意调换位置，问你可不可以变成目标序列 $b$。

## 思路
首先我们不难发现，如果场上有两个奇数相差不超过 $1$，那么就可以将这两个奇数和在一起，那么，此时奇数就可以任意移动了，因为两个奇数可以带着一个偶数一起挪到任意位置，读者可以自己去手玩一下，于是我们考虑到将所有的奇数放前面，同理，$b$ 也一样。

然后进行分类讨论：


0. 初始始个数不相同，输出 No。
1. $a$ 可以随便移动，但是 $b$ 不可以，这种情况是一定输出 No，因为 $a$ 中两个相邻的奇数是分不开的。
2. $a$ 不可以随便移动，$b$ 也不可以，那么这就是判断按照奇数每一段的偶数是不是相同的，注意如果个数小于等于 $2$ 是要看相对顺序的。
3. $a$ 可以，$b$ 也可以
  -  偶数的个数大于等于 $3$ 或等于 $1$，意味着偶数可以随别换。
  - 偶数的个数等于 $2$，此时偶数的位置换不了，需要看偶数的前后关系。    
  - 偶数的个数等于 $0$，此时奇数的位置换不了，需要看奇数的前后关系。

## 考场代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#if 1
#define SZ 1 << 20
char buf[SZ], *pa(buf), *pb(buf), pbuf[SZ], *pp(pbuf);
#define getchar() (pa == pb && (pb = buf + fread(pa = buf, 1, SZ, stdin)) == buf ? EOF : *pa++)
#define putchar(c) (pp - pbuf == SZ && fwrite(pp = pbuf, 1, SZ, stdout), *pp++ = (c))
struct IOS { IOS() { cin.tie(nullptr) -> sync_with_stdio(false); }} IOS;
struct Flush { ~Flush() { fwrite(pbuf, 1, pp - pbuf, stdout); }} Flush;
inline void read(char &c) { while (!isgraph(c = getchar())); }
inline void read(char *s) { char c; for (read(c); isgraph(c); c = getchar()) *s++ = c; *s = '\0'; }
inline void read(string &s) { s = ""; char c; for (read(c); isgraph(c); c = getchar()) s += c; }
template<class T> inline void read(T &x) { bool f = x = 0; char c; while (!isdigit(c = getchar())) f ^= c == 45; while (isdigit(c)) x = x * 10 + (c & 15), c = getchar(); f && (x = -x); }
inline void write(char c) { putchar(c); }
inline void write(char *s) { while (*s) putchar(*s++); }
inline void write(const char *s) { while (*s) putchar(*s++); }
inline void write(string s) { for (char c : s) putchar(c); }
template<class T> inline void write(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) write(x / 10); putchar(x % 10 ^ 48); }
#else
template<class T> void read(T &&x) { cin >> x; }
template<class T> void write(T x) { cout << x; }
#endif
template<class T> inline T read() { T x; return read(x), x; }
template<class T, class... t> inline void read(T &&x, t&&... y) { read(x), read(y...); }
template<class T, class... t> inline void write(T x, t... y) { write(x), write(y...); }
template<class T> inline void write(const char *bg, T l, const char *md, T r, const char *ed) { write(bg); if (l != r) for (write(*l); ++l != r; write(md), write(*l)); write(ed); }
int a[200005],t,b[200005],suma[200005],sumb[200005],mp[200005];
int main()
{
	t=read<int>();
	while(t--)
	{
		int n=read<int>();
		for(int i=1;i<=n;++i)
			read(a[i]),mp[a[i]]++;
		bool f=0;
		for(int i=1;i<=n;++i)
		{
			read(b[i]);
			mp[b[i]]--;
			if(mp[b[i]]<0)
				f=1,mp[b[i]]=0;
		}
		if(f)
		{
			for(int i=1;i<=n;++i)
				mp[a[i]]=0; 
			write("No\n");
			continue;
		}
		//意外的和ICPC武汉站的E/F很像？
		//我们发现，如果场上有两个奇数相差不超过1，那么就可以将这两个奇数和在一起，那么，此时奇数就可以随机移动了
		//我们考虑到将所有的奇数放前面 
		//同理，b也一样
		//然后就可以愉快的特判了? 
		//0)初始个数不相同，输出no  打勾 
		//1)a可以随便移动，但是b不可以，这种情况是一定输出no   打勾
		//2)a不可以随便移动，b也不可以，特殊性质A.     打勾
		//3)a可以，b也可以 
		//3.1)偶数的个数大于等于3或等于1,意味着偶数可以随别换    打勾
		//3.2)偶数的个数等于2，此时偶数的位置换不了,需要看偶数的前后关系。    打勾
		//3.3)偶数的个数等于0，此时奇数的位置换不了,需要看奇数的前后关系。    打勾
		int apr=0,bpr=0;
		for(int i=2;i<=n;++i)
		{
			apr|=(((a[i]&1)&&a[i-1]%2)|((a[i]&1)&&a[i-2]%2));
			bpr|=(((b[i]&1)&&b[i-1]%2)|((b[i]&1)&&b[i-2]%2));
		}
		if(apr!=bpr)
		{
			write("No\n");
			continue; 
		}
//		cout<<apr<<" "<<bpr<<" ";
		f=0;
		if(apr==0&&bpr==0)//特殊性质A 
		{
			//注意到我们需要在最后一个节点，放置1，因为若最后一坨是大于等于3的偶数，依旧可以交换 
			int lst=0;
			a[n+1]=b[n+1]=1;
			for(int i=1;i<=n+1;++i)
			{
				if((a[i]&1)!=(b[i]&1))
				{
					f=1;
					write("No\n");
					break;
				}
				if((a[i]&1)==1)//我们直接去考虑他和上一个的关系 
				{
					if(a[i]!=b[i])
					{
						f=1;
					write("No\n");
						break;
					}
					int x=i-lst-1;
					if(x==2)//此时并不能任意排序 
					{
						lst=i;
						continue;
					}
					sort(a+lst+1,a+i);//注意这里+1和减一是因为不能把a[lst]和a[i]一起排了 
					sort(b+lst+1,b+i);//排序，方便后面写题 
					lst=i;
				}
			}
			if(f)
				continue;
			f=1;
			for(int i=1;i<=n;++i)
				f&=(a[i]==b[i]);
			if(f)
					write("Yes\n");
			else
					write("No\n");
			continue; 
		}
		if(f)
			continue;
		int cnt1=0,cnt2=0;//偶数个数， 
		for(int i=1;i<=n;++i)
		{
			if(!(a[i]&1))
				suma[++cnt1]=a[i];
			if(!(b[i]&1))
				sumb[++cnt2]=b[i];
		}
		if(cnt2==2)//3.2)判偶数
		{
			f=1;
			for(int i=1;i<=cnt1;++i)
				f&=(suma[i]==sumb[i]);
			if(f)
					write("Yes\n");
			else
					write("No\n");
			continue; 
		}
		if(!cnt1)//3.3)判奇数
		{
			f=1;
			for(int i=1;i<=n;++i)
				f&=(a[i]==b[i]);
			if(f)
					write("Yes\n");
			else
					write("No\n");
			continue; 
		}
		write("Yes\n");//3.1)判大众 
		//两边都可以，代表着奇数小车可以随意移动
		//不过真的需要枚举吗？
		//似乎并不需要，3.1)必须输出 Yes，我们若奇数不同，那么一定会在0)判掉，如果偶数不同，也会在0)判掉。
		//所以我们只需要判断3.2)就行了。
		
		//不对，有异议  
		//三个1可以进行交换位置吗
		//1350-> 1503 -> 5103 ->5310
		//似乎是可以的，那四个呢，似乎也是可以的，因为我们可以理解为他在哪里游走，就是说只要有0就可以进行交换，所以需要一种3.3)的情况，也就是没有0 
		 
	}
	return 0;
}
/*
手造一组特殊性质A
2
4
1 2 4 5
1 4 2 5
12
2 4 6 1 2 6 4 4 3 4 6 4
6 4 2 1 4 6 2 4 3 6 4 4

*/ 
```

---

### 题解 5：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：__O_v_O__（UID 752549）
- 发布时间：2026-10-01 17:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yw8bz3se

先把 $A$ 和 $B$ 元素集合不一样的情况判断了。

考虑 $A_i+A_{i+1}+A_{i+2}$ 是偶数的条件为：它们三个都是偶数，或者两奇一偶。发现这个条件和奇偶性关系很大，不妨先把所有元素模 $2$ 考虑（先不考虑偶数内部和奇数内部的顺序）。

首先，如果没有两个 $1$ 距离 $\le 2$，那么所有 $1$ 都是动不了的，然后两个 $1$ 之间的 $0$ 可以任意重排，这是容易判断的。

否则可以移动 $1$ 的位置。考虑尽量把 $1$ 向左移，容易发现 `0110` 可以变成 `1100` 或者 `0011`，就是两个连续的 $1$ 可以在 $0$ 里面左右任意移动。推广一下，三个和更多的 $1$ 也可以任意移动。于是显然所有 $1$ 都能集合在一起堆到最左边，$0$ 都在最右边。

现在加上奇偶内部相对顺序的问题。偶数内部显然可以任意换（三个偶数可以操作），我们猜想奇数也是可以任意换的。容易证明：比如对于 `1111100`，我们想交换第三、四个 `1`，就变成 `1110110`，然后对中间的 `101` 做操作即可。所以可以交换相邻两个数，于是可以任意重排。

总结一下条件：首先 $A$ 和 $B$ 必须同时存在或不存在两个 $1$ 距离 $\le 2$，因为这两种显然无法互相操作得到。如果都不存在，那么 $A,B$ 所有 $1$ 的位置和值都需要一样，然后两个 $1$ 之间的 $0$ 形成的集合也需要一样；如果都存在就一定可以。

然而交上去会 WA，会有一些 Corner：

- 对于都不存在的情况，如果两个 $1$ 之间只有 $\le 2$ 个 $0$，是没法操作的，必须逐位相同。

- 对于都存在的情况，如果只有两个 $0$，这两个 $0$ 的相对顺序也不能改变。

**AC code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define NO {cout<<"No";return 0;}
const int N=5e5+5;
int n,a[N],b[N],p[N],q[N],c1,c2,f1,f2;
int t1[N],t2[N];
bool pd(int l,int r){//A[l,r]和B[l,r]能否变为相等 
	if(l>r)return 1;
	int k1=0,k2=0;
	for(int i=l;i<=r;i++)
		t1[++k1]=a[i],t2[++k2]=b[i];
	if(r-l>1)sort(t1+1,t1+k1+1),sort(t2+1,t2+k2+1);//必须长度>2才能重排 
	for(int i=1;i<=k1;i++)
		if(t1[i]!=t2[i])return 0;
	return 1;
}
signed main(){
	ios::sync_with_stdio(0),cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++)cin>>b[i];
	for(int i=1;i<=n;i++)if(a[i]&1)p[++c1]=i;
	for(int i=1;i<=n;i++)if(b[i]&1)q[++c2]=i;
	for(int i=2;i<=c1;i++)
		if(p[i]-p[i-1]<=2)f1=1;
	for(int i=2;i<=c2;i++)
		if(q[i]-q[i-1]<=2)f2=1;
	if(c1==0){
		cout<<(pd(1,n)?"Yes":"No");
		return 0;
	}
	if(c1==n){
		for(int i=1;i<=n;i++)if(a[i]!=b[i])NO;
		cout<<"Yes";
		return 0;
	}
	if(!pd(1,n)||(f1^f2))NO
	if(f1){
		if(n-c1!=2)cout<<"Yes";
		else{//只有两个偶数
			int n1,n2;
			for(int i=1;i<=n;i++)
				if(!(a[i]&1)){n1=a[i];break;}
			for(int i=1;i<=n;i++)
				if(!(b[i]&1)){n2=b[i];break;}
			cout<<(n1==n2?"Yes":"No");
		}
	}else{
		for(int i=1;i<=c1;i++)
			if(p[i]!=q[i]||a[p[i]]!=b[q[i]])NO//位置和值都要相等 
		if(!pd(1,p[1]-1)||!pd(p[c1]+1,n))NO
		for(int i=2;i<=c1;i++)
			if(!pd(p[i-1]+1,p[i]-1))NO
		cout<<"Yes";
	}
	return 0;
} 
```

---

### 题解 6：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：perD（UID 735763）
- 发布时间：2025-11-14 09:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6h78clvc

### Solution

分讨题。

显然的想法是将「A 变成 B」转化为「A 变成 C 且 B 也变成 C」。其中 C 是以某种规则进行排列后的序列，现在我们来制定这种规则。

对于相邻的三个数之和为偶数，奇偶性情况只有两种：全偶，一偶两奇。考虑分类讨论。

如果不存在一偶两奇：则序列中的某个位置可以改变当且仅当它属于某个极长连续偶段，规则设置为排序每个极长连续偶段即可。

如果存在一偶两奇：则这种位置上的偶数可以在奇数中任意交换，那么不妨将奇偶分开，奇数可以被重新排列成任意状态，偶数在个数不少于 3 时也可以被重新排列成任意状态，设置规则为分别排序这两部分即可。

### Code

```cpp
/* ChongYun */
#include<bits/stdc++.h>
#define START_LL 1
#define ll long long
#ifdef START_LL
#define int ll
#endif
using namespace std;
#define start(x) using namespace x
#define ull unsigned long long
#define pii pair<int,int>
#define fir first
#define sec second
namespace IO{
	inline int read(){
	    register int x=0,f=1;
	    register char ch=getchar();
	    while(ch<'0'||ch>'9'){
	    	if(ch=='-') f=-1;
	    	ch=getchar();
		}
	    while(ch>='0'&&ch<='9') x=x*10+(ch^48),ch=getchar();
	    return x*f;
	}
	inline void write(int x){
		if(x<0) x=-x,putchar('-');
	    if(x>9) write(x/10);
	    putchar((x%10)^48);
	}
	inline void write(int x,char ch){ write(x),putchar(ch); }
	inline void write(string Str){ register int i=0,__=Str.size(); while(i<__) putchar(Str[i]),++i; }
	inline void write(string Str,char ch){ write(Str),putchar(ch); }
}start(IO);
const int N=2e5+5;
int n,A[N],B[N];
int check(int *a){
	for(int i=1;i+2<=n;++i) if((a[i]&1)+(a[i+1]&1)+(a[i+2]&1)==2) return 1;
	return 0;
}
vector<int> vec[2];
void Sort(int *a){
	if(!check(a)){
		for(int i=1,j;i<=n;i=j+1){
			for(j=i;j<=n&&(a[j]&1^1);++j);
			if(j-i>=3) sort(a+i,a+j);
		}
	}else{
		vec[0].clear(),vec[1].clear();
		for(int i=1;i<=n;++i) vec[a[i]&1].push_back(a[i]);
		for(int i=0,tot=0;i<2;++i) for(int j:vec[i]) a[++tot]=j;
		int c=vec[0].size();
		sort(a+c+1,a+n+1);
		if(c>=3) sort(a+1,a+c+1);
	}
}
void solve(){
	n=read();
	for(int i=1;i<=n;++i) A[i]=read();
	for(int i=1;i<=n;++i) B[i]=read();
	Sort(A),Sort(B);
	for(int i=1;i<=n;++i) if(A[i]^B[i]) return write("No\n");
	return write("Yes\n");
}
signed main(){
	int T=1;
	while(T--) solve();
	return 0;
}


```

---

### 题解 7：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：happy_zero（UID 731925）
- 发布时间：2025-09-08 11:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qffz4d17

显然，三个数可以被重新排列当且仅当其全是偶数或恰有两个奇数。

下文称排序完完全相同为“相似”，按原来的顺序排好为“全等”，位置一一对应相等为“位置相同”。

分类讨论一下：

- 若 $a,b$ 不相似，则无解。
- 若偶数个数为 $2$ 且不全等，则无解。因为没有办法交换这两个偶数。
- 否则，若 $a,b$ 全为奇数且不全等，则无解。特别地，除去这种情况，若存在两个奇数使得距离 $\le 2$ 则一定满足后者，因此下文将这两个条件视为等价。
- 否则，若 $a$ 存在满足后者的三个数而 $b$ 不存在，或 $b$ 存在而 $a$ 不存在，一定无解。因为一定存在一对距离 $\le 2$ 的奇数到最后还是 $\le 2$ 的，且距离 $>2$ 的一定不可能变成 $\le 2$ 的。
- 否则，$a,b$ 都不存在满足后者的三个数，此时只能对偶数进行交换，若 $a,b$ 的所有奇数全等且位置相同，且对于每个极长的偶数段都应相似则有解，否则无解。
- 否则，一定有解：此时 $a$ 所有奇数可以被移到一起，同时每次可以借助偶数交换两个相邻的数的位置，容易发现一定可以使所有奇数排序，同时由于 $b$ 也存在奇数距离 $\le 2$ 所以一定可以把奇数挪到 $b$ 的位置，剩下的偶数也可以排列位置。

上述过程都可以线性实现。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;
int a[N], b[N], n;
inline bool eql(int l, int r) {
    vector <int> pa, pb;
    for (int i = l; i <= r; i++) {
        pa.push_back(a[i]);
        pb.push_back(b[i]);
    }
    sort(pa.begin(), pa.end());
    sort(pb.begin(), pb.end());
    for (int i = 0; i <= r - l; i++)
        if (pa[i] ^ pb[i]) return 0;
    return 1;
}
inline bool move(int a[]) {
    for (int i = 1; i <= n; i++) 
        if ((a[i] & 1) && ((a[i + 1] & 1) || (a[i + 2] & 1))) return 1;
    return 0;
}
inline bool chk() {
    if (!eql(1, n) || move(a) != move(b)) return 0;
    int s = 0;
    for (int i = 1; i <= n; i++) s += a[i] & 1;
    if (!s) {
        for (int i = 1; i <= n; i++)
            if (a[i] ^ b[i]) return 0;
        return 1;
    }
    if (!move(a)) {
        a[n + 1] = b[n + 1] = 1;
        for (int i = 1, j = 0; i <= n + 1; i++) 
            if (a[i] & 1) {
                if (a[i] ^ b[i]) return 0;
                if (!eql(j + 1, i - 1)) return 0;
                j = i;
            }
        return 1;
    } else if (n - s < 3) {
        vector <int> p1, p2;
        for (int i = 1; i <= n; i++)
            if (a[i] & 1 ^ 1) p1.push_back(a[i]);
        for (int i = 1; i <= n; i++)
            if (b[i] & 1 ^ 1) p2.push_back(b[i]);
        for (int i = 0; i < p1.size(); i++)
            if (p1[i] ^ p2[i]) return 0;
    } 
    return 1;
}
int main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
    cin >>  n;
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 1; i <= n; i++) cin >> b[i];
    cout << (chk() ? "Yes" : "No");
    return 0;
}
```

---

### 题解 8：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：skyskyCCC（UID 541739）
- 发布时间：2024-04-12 20:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mfyb2aau

## 前言。
一道还不错的分类讨论题，本身涉及的知识点不多，就是细节比较多，细心点调是没有什么大问题的。

题意简述：给定两个长为 $n$ 的序列 $a$ 和 $b$。选定一个 $i$ 使其满足 $1\leq i\leq n-2$ 的条件。如果 $a_i+a_{i+1}+a_{i+2}$ 的值为偶数，那么可以任意交换这三个数。请问能否通过这种操作使得序列 $a$ 变成序列 $b$。
## 分析。
根据我们小学的知识，我们不难发现，如果保证三个数的和为偶数，那么仅存在两个情况：要么均是偶数，要么一个偶数，两个奇数。

我们先从一个奇数，两个偶数的情况入手。考虑构造。分成两个情况：在 $a_i$ 前的数的奇偶性来分类讨论。设 $a_i$ 为偶数且 $a_{i+1}$ 和 $a_{i+2}$ 均是奇数。如果 $a_{i-1}$ 为偶数，那么必定能够使 $a_{i-1}$ 移动到 $a_{i+2}$ 后面去，且前面的序列不变，同时构造除了一个新的区间及 $a_i+a_{i+1}+a_{i+2}$ 放在前面。举个例子：
```
1 2 5 7 //因为1，2，5的和为偶数，所以符合条件，交换1和5的位置。
5 2 1 7 //因为2，1，7的和为偶数，所以符合条件，交换位置。
5 7 2 1 //因为5，7，2的和为偶数，所以符合条件，交换位置。
2 5 7 1 //注意此时存着一个新的区间即2 5 7。
```
事实上，我们不难将其拓展到一般情况下，因为在其中的交换对于任意的这种情况都是可以构造出来的。同理，如果我们将 $a_{i-1}$ 看做是偶数，那么通过交换 $a_i$ 和 $a_{i+1}$ 以及 $a_{i+2}$ 的位置即可使 $a_{i-1}$ 和 $a_{i+1}$ 与 $a_{i+2}$ 构成一个新的区间。举个例子：
```
2 4 5 7 //4+5+7为偶数，所以交换。
2 5 7 4 //此时2+7+5为偶数，构成一个新的。
```
仍然可以拓展到一般情况。所以我们可以得出结论：相邻的三个数中有一个偶数，两个奇数时，这两个奇数可以一起向左边或者右边移动（右边和上面的左边同理）一位，构造出一个新的合法区间。那么我们在任意交换的过程中，考虑每一个数的相对位置的变化情况。我们不妨设有两个奇数 $f$ 和 $s$ 存在。同时有一个合法区间 $x+y+z$ 存在（这个区间仍然是第一个数为偶数，后两个数为偶数）。那么我们显然可以让 $s$ 和 $x+y$ 组合成为一个新的区间，然后 $i$ 也可以同 $x+y$ 组合，然后通过移动，我们就可以再使得 $x+y+z$ 的区间再次存在，所以此时我们可以总结出一个规律：如果三个数可以组成一个合法区间，那么奇数的相对顺序可以随意改变，并且偶数的相对顺序不变。

注意到，在一个偶数，两个奇数的情况下，偶数的顺序是不会受到影响的，而可以改变相对顺序的只能是三个偶数的情况，此时因为均是偶数，所以可以任意交换，使得其相对顺序改变。此时算法就很显然了，先去判断一下是否存在合法区间然后分成是否存在三个偶数的合法区间，如果 $a$ 和 $b$ 均有，那么肯定可以，如果只有一个存在那么不行。如果两个都没有，判断一些奇数和偶数的相对位置能不能对应即可。相应的，如果序列中只有 $1$ 个或者 $2$ 个偶数，此时偶数的相对顺序是固定的，则直接暴力判断偶数的相对顺序能否对应即可。剩下的都是奇数的情况，都是奇数肯定交换不了，所以判断一下是否严格上下对应，直接输出即可。

代码如下，仅供参考：
```
#include<iostream>
#include<algorithm>
#include<cstring>
#include<cmath>
using namespace std;
int n,a[200005],b[200005];
int a2[200005],b2[200005],flag;
int tot1,tot2,sum;
template <typename T> void read(T &x){
	x = 0;
	bool f = 0;
	char c = getchar();
	while (c < '0' || c > '9') f |= c == '-', c = getchar();
	while (c >= '0' && c <= '9') x = (x << 3) + (x << 1) + (c ^ 48), c = getchar();
	if (f) x = -x;
}
template <typename T> void write(T x){
	if (x < 0) putchar('-'), x = -x;
	if (x < 10) putchar(x + '0');
	else write(x / 10), putchar(x % 10 + '0');
}
bool cheak1(){
	sum=0;
	for(int i=1;i<=n-2;i++){
		if(((a[i]&1)+(a[i+1]&1)+(a[i+2]&1))==2){
			tot1=tot2=0;
			//判断一些偶数的移动情况。 
	        for(int i=1;i<=n;i++){
		        if(!(a[i]&1)){
				    a2[++tot1]=a[i];
				}
		        if(!(b[i]&1)){
				    b2[++tot2]=b[i];
				}
        	}
	        if(tot1==2&&a2[1]!=b2[1]){//只有两个偶数
		        return 0;
	        } 
	        return 1;
		}
	}
	for(int i=1;i<=n;i++){
		a2[i]=a[i];
		b2[i]=b[i];
		//记得还原一些。 
	}
	for(int i=1;i<=n;i++){
		if((a2[i]&1)&&(a2[i]!=b2[i])){
			return 0;
		}//奇数不对于，相对位置不可改变。 
		if(a2[i]&1){
			sort(a2+sum,a2+i);
			sort(b2+sum,b2+i);
			for(int j=sum;j<=i-1;j++){
				if(a2[j]!=b2[j]){
					return 0;
				}
			}
			if(((i-1)-sum)==2&&a[i-1]!=b[i-1]){
				return 0;
			}
			sum=i;
		}
	}
	sort(a2+sum,a2+n+1);
	sort(b2+sum,b2+n+1);
	if(n-sum==2&&a2[n]!=b2[n]){ 
		return 0;
	}
	return 1;
}
int main(){
	read(n);
	for(int i=1;i<=n;i++){
		read(a[i]);
		a2[i]=a[i];
	}
	for(int i=1;i<=n;i++){
		read(b[i]);
		b2[i]=b[i];
	}
	//记录序列。 
	sort(a2+1,a2+n+1);
	sort(b2+1,b2+n+1);
	//排序用来判断是否存在的数相同。 
	for(int i=1;i<=n;i++){
		if(a2[i]!=b2[i]){
			printf("No");
			return 0;
		}//有的数个数不同，不能构造。 
	}
	for(int i=1;i<=n;i++){
		if(a[i]&1){
			flag=1;
			break;
		}//奇数。 
	}
	if(!flag){
		cout<<"Yes\n";
		return 0;
	}//均是一种数合法的情况，肯定可以。 
	if(!cheak1()){
		cout<<"No\n";
		return 0;
	}
	for(int i=1;i<=n;i++){
	    swap(a[i],b[i]);
	}
	if(!cheak1()){
		cout<<"No\n";
		return 0;
	}
	cout<<"Yes\n";
	return 0;
}
```
## 后记。
大家如有疑问，可以在评论区提出，我会尽力解答的。

---

### 题解 9：题解 AT_arc155C 【Even Sum Triplet】

- 作者：_Imaginary_（UID 148507）
- 发布时间：2023-01-29 22:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/whqcf7dr

### 前言

比赛时死活调不出来，赛后 2 分钟就 AC 了，成功错失一次蓝名的好机会。

## Problem

给你两个数列，可以进行如下操作：

选取连续 3 个数，如果它们的和是偶数，那么可以随便排列。

问第一个能否变成第二个。

## Solution

最简单的，如果组成两个数列的数不全一样，直接寄。这个开个桶或者排序一遍都可以。考虑剩下来的情况。

一个直观的想法是，按奇偶分类。可以发现，能够操作当且仅当：

- 三个偶数

- 一个偶数两个奇数


可以发现，在一堆连续偶数中，只要超过 2 个，就可以随便排列。

首先，如果所有的奇数都动不了，那么除非这些奇数本来 $A$ 和 $B$ 就对应相同，否则肯定寄。

举个例子：

```
9 8 2 4 3 4 6 3
9 2 4 8 3 6 4 3
```

当 $A$ 和 $B$ 的奇数对应相同时，所有偶数被分成了若干块，只能在块内移动。所以，开个桶比较每个块内是否对应相同即可。

在上面的例子中，`4 6` 不能变成 `6 4`，所以寄了，由此：

**特判**：如果一个块内只有两个偶数，那它们不能移动。

现在，只要有一个奇数能动，那就可以把两个奇数并在相邻的两项。

举例：

```
1 1 [4 5 1] 4
1 1 [1 5 4] 4
```

记 `0` 为偶数，`1` 为奇数，那么 `1 0 1 -> 1 1 0`，所以可以并在一起。

并在一起后，还可以平移：`1 1 0 <-> 0 1 1`；

它们还能交换顺序：`1 3 2 <-> 3 1 2`；

对于一长串的 `1`，可以整体平移：

```
111110
111011
101111
011111
```

感性理解可知，每次可以选一长串的奇数，不断把别的奇数并进来，直到形成一大串，然后移到最左端。

此时，所有偶数都在最右端。

根据前面提到的，奇数之间可以借助偶数交换相邻两个，所以不断地操作可以把奇数进行排序。

**注意特判只有两个偶数的情况**：如果偶数的个数超过 3 个，那么可以用操作随便乱动。否则，偶数的**相对位置**就被定死了。

最后，所有操作都是可逆的，那么如果 $B$ 也能类似操作成一堆奇数在最左边，就可行。

如果 $B$ 不能呢？那肯定寄了。因为 $A$ 能操作到的都是能够进行操作的数组。

我的处理方法是：把 $A$ 和 $B$ 交换，再看看行不行。

具体看代码。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=200005;
int n;
int a[N],b[N],c[N],d[N];
bool check()// 如果奇数可以移动，检查偶数
{
	int t1=0,t2=0;
	for(int i=1;i<=n;i++)
	{
		if(!(a[i]&1)) c[++t1]=a[i];
		if(!(b[i]&1)) d[++t2]=b[i];
	}
	if(t1==2&&c[1]!=d[1])// 只有两个偶数
	{
		return 0;
	}
	return 1;
}
bool solve()
{
	for(int i=1;i<=n-2;i++)
	{
		int t=(a[i]&1)+(a[i+1]&1)+(a[i+2]&1);
		if(t==2)
			return check();
	}
	int lst=0;
	for(int i=1;i<=n;i++)
	{
		c[i]=a[i];
		d[i]=b[i];
	}
	for(int i=1;i<=n;i++)
	{
		if((c[i]&1)&&(c[i]!=d[i]))//奇数不对应相同，且不能移动，一定不行
			return 0;
		if(c[i]&1)
		{
			sort(c+lst,c+i);
			sort(d+lst,d+i);
			for(int j=lst;j<=i-1;j++)//这一块内偶数的构成不同
				if(c[j]!=d[j])
					return 0;
			if((i-1)-lst==2&&a[i-1]!=b[i-1])//检查2个偶数的问题
				return 0;
			lst=i;
		}
	}
	sort(c+lst,c+n+1);
	sort(d+lst,d+n+1);
	if(n-lst==2&&c[n]!=d[n])//检查2个偶数的问题
	{
		return 0;
	}
	return 1;
}
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&a[i]);
		c[i]=a[i];
	}
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&b[i]);
		d[i]=b[i];
	}
	sort(c+1,c+n+1);
	sort(d+1,d+n+1);
	for(int i=1;i<=n;i++)
	{
		if(c[i]!=d[i])
		{
			printf("No");
			return 0;
		}
	}
	bool ok=0;
	for(int i=1;i<=n;i++)
	{
		if(a[i]&1)
		{
			ok=1;
			break;
		}
	}
	if(!ok)
	{
		printf("Yes");
		return 0;
	}
	bool t1=solve();
	if(!t1)
	{
		printf("No");
		return 0;
	}
	for(int i=1;i<=n;i++) swap(a[i],b[i]);
	bool t2=solve();
	if(!t2)
	{
		printf("No");
		return 0;
	}
	printf("Yes");
	return 0;
}

```

---

### 题解 10：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：_pig_（UID 989034）
- 发布时间：2026-03-26 17:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mcg47afn

$\Large\text{Solution}$

神秘脑子题。

首先相邻的长度 $\ge 3$ 的偶数可以随意重排。

另一个较为显然的事情：两个距离不超过 $2$ 的奇数可以一起到处跑，还可以运输偶数。同时撞到其他奇数可以换两个继续。如果最后的结果中也有两个距离小的奇数，那么就肯定可以……吗？等会儿再讲一个特殊情况。

考虑首先判断两个数组排序后相同和全奇全偶。

然后看有无上下是否都有两个较近的奇数，如果两边都有意味着奇数可以乱动。如果有一边没有，那么就需要奇数位置全部相同且把偶数分成的若干段集合相同。

此时有两个地方会遇到特殊情况：如果全局只有两个偶数，那么这两个偶数的在上下的相对位置必须相同，不然模拟可发现二者无法交换位置。第二个是如果奇数切出的某个偶数段只有两个偶数，这两个偶数也交换不了。

$\Large\text{Code}$

```cpp
#include <bits/stdc++.h>
//#define int long long
#define x first
#define y second
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair <int, int> pii;
typedef pair <int, pii> piii;
const double PI = acos (-1);
const double eps = 1e-10;
const int N = 2e5 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
//const int mod = 998244353;
int a[N], b[N], cnta[N], cntb[N];
signed main()
{
    cin.tie (0);
    ios :: sync_with_stdio (false);
    int n;
    cin >> n;
    int cntodd = 0, cnteven = 0;
    for (int i = 1; i <= n; i++)
        cin >> a[i], cnta[a[i]]++, cntodd += (a[i] % 2 == 1), cnteven += (a[i] % 2 == 0);
    for (int i = 1; i <= n; i++)
        cin >> b[i], cntb[b[i]]++;
    for (int i = 1; i <= 200000; i++)
        if (cnta[i] != cntb[i]) return cout << "No\n", 0;
    if (n == cntodd)
    {
        for (int i = 1; i <= n; i++)
            if (a[i] != b[i]) return cout << "No\n", 0;
        return cout << "Yes\n", 0;
    }
    if (n == cnteven) return cout << "Yes\n", 0;
    if (cnteven == 2)
    {
        int ax = 0, ay = 0, bx = 0, by = 0;
        for (int i = 1; i <= n; i++)
        {
            if (a[i] % 2 == 0)
            {
                if (!ax) ax = a[i];
                else ay = a[i];
            }
            if (b[i] % 2 == 0)
            {
                if (!bx) bx = b[i];
                else by = b[i];
            }
        }
        if (ax != bx || ay != by) return cout << "No\n", 0;
    }
    bool aa = false, bb = false;
    for (int i = 1; i < n; i++)
        if (a[i] % 2 && a[i + 1] % 2 || a[i] % 2 && a[i + 2] % 2)
        {
            aa = true;
            break;
        }
    for (int i = 1; i < n; i++)
        if (b[i] % 2 && b[i + 1] % 2 || b[i] % 2 && b[i + 2] % 2)
        {
            bb = true;
            break;
        }
    if (aa && bb) return cout << "Yes\n", 0;
    // else if (aa || bb) return cout << "No\n", 0;
    else
    {
        multiset <int> sa, sb;
        for (int i = 1; i <= n; i++)
        {
            if ((a[i] + b[i]) % 2) return cout << "No\n", 0;
            if (a[i] % 2 && a[i] != b[i])
                return cout << "No\n", 0;
            else if (a[i] % 2)
            {
                if (sa != sb) return cout << "No\n", 0;
                if (sa.size () == 2)
                {
                    if (a[i - 1] != b[i - 1] || a[i - 2] != b[i - 2])
                        return cout << "No\n", 0;
                }
                sa.clear (), sb.clear ();
            }
            else sa.insert (a[i]), sb.insert (b[i]);
        }
        if (sa != sb) return cout << "No\n", 0;
        else return cout << "Yes\n", 0;
    }
    return 0;
}
```

---

### 题解 11：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：ini2015_____（UID 1423269）
- 发布时间：2025-12-29 21:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pvoqaxnp

这也太没意思了。

首先考虑这个条件就是 $A_i,A_{i+1},A_{i+2}$ 要么有两个奇数，要么有三个偶数，考虑对是否存在两个奇数进行分类讨论。

如果 $A_{i},A_{i+1},A_{i+2}$ 内部不存在两个奇数，那么显然我们只能进行三个偶数之间的交换，我们看奇数之间的块内部个数是否相等即可。

如果存在两个奇数，那我们可以任意交换奇偶数之间的位置，但是你最终的时候仍然需要存在两个位置之差 $\le 2$ 的奇数，这样才是充要的。

然后直接这样写是过不去的，你发现如果一个段内只有两个偶数的话，那么偶数之间的相互顺序是无法改变的，这样就对了。

时间复杂度 $O(n)$。

---

### 题解 12：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：ycy1124（UID 1199534）
- 发布时间：2025-11-17 20:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bpaga6aa

模拟赛 T2。跟今年武汉 ICPC 的 E 题有点像。
### 思路
手玩不难发现两个奇数带着一个偶数可以随意。因此考虑拿两个奇数和一个偶数将所有数都挪回位置。先将没有能移动的两个奇数和一个偶数的情况特判掉。

然后对于能移动的，首先要保证每种数字的数量相同。并且我们发现，在用两个奇数和一个偶数移动的过程中，并不能调换两个偶数的顺序。但是如果我们有三个即以上的偶数，可以将他们移动到一起后随意排序。否则对于小于等于两个偶数，则需要进行特判。最后保证初始序列和最终序列都有能移动的两个奇数和一个偶数的组合即为合法。

对于特判，我们发现此时奇数无法移动，但是如果两个奇数之间间隔了大于等于 $3$ 个的偶数则这些偶数可以任意排序，特判一下即可。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;

const int N = 200005;

int t, n, a[N], b[N], cnt[N];

int main (){
	
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	
//	freopen("love.in", "r", stdin);
//	freopen("love.out", "w", stdout);
	t = 1;
	
	int id = 0;
	
	while(t --) {
		for(int i = 1; i <= n; i ++) {
			cnt[a[i]] = cnt[b[i]] = 0;
		}
		
		cin >> n;
		
		int vis2 = 0;
		
		for(int i = 1; i <= n; i ++) {
			cin >> a[i];
			
			if(!(a[i] % 2)) {// 记录偶数个数
				vis2 ++;
			}
			
			cnt[a[i]] ++;
		}
		
		for(int i = 1; i <= n; i ++) {
			cin >> b[i];
			cnt[b[i]] --;
		}
		
		bool vis = 0;
		
		for(int i = 1; i <= n; i ++) {
			if(cnt[a[i]] || cnt[b[i]]) {// 数字集合不相同，必然无解
				vis = 1;
			}
		}
		
		if(vis) {
			cout << "No\n";
			continue;
		}
		
		for(int i = 1; i <= n; i ++) {
			if(a[i] != b[i]) {
				vis = 1;
			}
		}
		
		if(!vis) {// 一开始就相同
			cout << "Yes\n";
			continue;
		}
		
		vis = 0;
		
		bool vis1 = 0;
		
		for(int i = 1; i <= n - 2; i ++) {// 是否有可移动的奇偶组合
			if((a[i] + a[i + 1] + a[i + 2]) % 2 == 0 && (a[i] % 2 == 1 || a[i + 1] % 2 == 1 || a[i + 2] % 2 == 1)) {
				vis = 1;
			}
			
			if((b[i] + b[i + 1] + b[i + 2]) % 2 == 0 && (b[i] % 2 == 1 || b[i + 1] % 2 == 1 || b[i + 2] % 2 == 1)) {
				vis1 = 1;
			}
		}
		
		if(vis1 ^ vis) {// 一个有可移动组合另一个没有必然无解
			cout << "No\n";
			continue;
		}
		
		if(!vis1 && !vis) {// 没有可移动组合
			for(int i = 1; i <= n; i ++) {
				if(a[i] % 2 == 0) {
					int tmp = i;
					
					while(tmp + 1 <= n && a[tmp + 1] % 2 == 0) {
						tmp ++;
					}
					
					if(tmp - i + 1 >= 3) {// 对于连续的大于等于 3 个偶数排序
						sort(a + i, a + tmp + 1);
					}
					
					i = tmp;
				}
			}
			
			for(int i = 1; i <= n; i ++) {
				if(b[i] % 2 == 0) {
					int tmp = i;
					
					while(tmp + 1 <= n && b[tmp + 1] % 2 == 0) {
						tmp ++;
					} 
					
					if(tmp - i + 1 >= 3) {
						sort(b + i, b + tmp + 1);
					}
					
					i = tmp;
				}
			}
			
			bool tag = 0;
			
			for(int i = 1; i <= n; i ++) {
				if(a[i] != b[i]) {
					tag = 1;
				}
			}
			
			if(tag) {
				cout << "No\n";
			}
			else {
				cout << "Yes\n";
			}
		}
		else {
			if(vis2 < 3) {// 偶数数量小于 3 偶数顺序无法变换
				int w1 = 0, w2 = 0;
				
				for(int i = 1; i <= n; i ++) {
					if(a[i] % 2 == 0) {
						w1 = a[i];
						break;
					}
				}
				
				for(int i = 1; i <= n; i ++) {
					if(b[i] % 2 == 0) {
						w2 = b[i];
						break;
					}
				}
				
				if(w1 == w2) {
					cout << "Yes\n";
				}
				else {
					cout << "No\n";
				}
			}
			else if(vis2 >= 3) {// 否则可以变换。
				cout << "Yes\n";
			}
			else {
				cout << "No\n";
			}
			
			continue;
		}
	}
	
	return 0;
}
```

---

### 题解 13：奇偶！

- 作者：mk14_61（UID 957733）
- 发布时间：2025-11-17 15:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/70hx3wt2

T2，讨厌的大分讨，压哨绝杀了。

题意是给定 $a$ 序列问是否能通过重排和为偶数的相邻三个数变为 $b$ 序列。

## 思路

发现能交换而且仅当形如偶偶偶或偶奇奇。

先判掉数量不等，串完全相等两种情况。

- 尝试把所有奇数扔到左边，再一个一个把偶数插回去。

- 若存在偶奇奇。

  - 此时一定可以完成上述操作，且偶数奇数间的顺序是不重要的，偶数当然可以换，奇数可以插个偶数到中间也可以任意换。

  - 但考虑如下数据：

  - 若有 $1,1,1,2,2,2,2 \to 1,2,2,1,2,2,1$，插入至 $1,2,2,1,1,2,2$ 时发现若再塞 $2$ 到两个 $1$ 间就没有两个奇数来凑偶奇奇了，于是此例不合法。

  - 当然若最终状态改为 $1,2,2,2,1,2,1$ 就是可行的了，若改为 $1,2,1,2,2,2,1$ 呢？我们可以先变为 $1,1,2,2,2,2,1$，再扔一个 $2$ 到前面的 $1$ 中就合法了，于是我们可以得到这种方案可行的充要条件：最终状态中存在一对奇数间有 $\le 1$ 个偶数。

  - 那么这种操作方案的最优性呢？

    - 发现充要条件可以转换为存在偶奇奇，而操作仅能重排于是偶奇奇是不会消失的。
    - 操作方案不能实现而且仅当最终状态不存在偶奇奇，此时一定不合法，于是最优性得证。

  - 注意一个细节，偶数数量为 $2$ 时无法改变相对顺序，需要判掉。

- 考虑不存在则奇数动不了，偶数随便动，判每个以奇数为分界线数量相等即可，类似的长度为 $\le 2$ 时无法更改顺序要求每项相等。

## code

```c++
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5 + 7;
int n, a[N], b[N], t1[N], t2[N], vis;

bool check(int l, int r) {//判断一段偶段是否合法 
	if (r - l + 1 < 3) {//长度<3无法换
		for (int j = l; j <= r; j ++)
			if (a[j] != b[j])
				return 0;
	}
	else {//长度>=3要求数量相同 
		for (int j = l; j <= r; j ++) {
			if (t1[a[j]] != t2[a[j]])
				return 0;
		}
	}
	return 1; 
}

int main() {
    cin >> n;
    for (int i = 1; i <= n; i ++)
        cin >> a[i], t1[a[i]] ++;
    for (int i = 1; i <= n; i ++)
        cin >> b[i], t2[b[i]] ++;

    for (int i = 1; i <= n; i ++) {//判数量
        if (t1[a[i]] != t2[a[i]]) {
            cout << "No\n";
            vis = 1;
            break;
        }
    }
    if (vis)
        continue;

    bool o = 0;//判相等 
    for (int i = 1; i <= n; i ++)
        if (a[i] != b[i])
            o = 1;
    if (!o) {
        cout << "Yes\n";
        continue;
    }

    o = 0;//判初始串是否存在形如奇奇偶 
    for (int i = 1; i + 2 <= n; i ++)
        if (a[i] % 2 + a[i + 1] % 2 + a[i + 2] % 2 == 2)
            o = 1;

    if (!o) {//不存在奇奇偶
        for (int i = 1; i <= n; i ++)
            t1[a[i]] = t2[b[i]] = 0;
        int lst = 0;
        for (int i = 1; i <= n; i ++) {
            if (a[i] != b[i] && (a[i] % 2 || b[i] % 2)) {//奇数不能换 
                cout << "No\n", vis = 1;
                break;
            }
            if (a[i] % 2) {
                if (!check(lst + 1, i - 1)) {
                    cout << "No\n", vis = 1;
                    break;
                }
                for (int j = lst; j <= i; j ++)//开始新段 
                    t1[a[j]] = t2[b[j]] = 0;
                lst = i;
            }
            else
                t1[a[i]] ++, t2[b[i]] ++;
            if (vis)
                break;
        }
        if (!vis && !check(lst + 1, n))
            cout <<"No\n", vis = 1;
        if (!vis)
            cout << "Yes\n";
    }
    else {
        int numo = 0, o = 0;
        for (int i = 1; i + 2 <= n; i ++)//判断最终串中是否包含奇偶奇 
            if (b[i] % 2 + b[i + 1] % 2 + b[i + 2] % 2 == 2)
                o = 1;
        if (!o) {
            cout << "No\n";
            continue;
        }

        o = 0;
        for (int i = 1; i <= n; i ++) {//判断偶数数量为2 
            if (a[i] % 2 == 0) {
                numo += (a[i] % 2 == 0);
                if (!o)
                    o = a[i];
            }
        }
        if (numo == 2) {//偶数数量为2时无法改变相对位置 
            for (int i = 1; i <= n; i ++) {
                if (b[i] % 2 == 0 && b[i] == o) {
                    cout << "Yes\n";
                    break;
                }
                else if (b[i] % 2 == 0) {
                    cout <<"No\n";
                    break;
                }
            }
        }
        else
            cout << "Yes\n";
    }
	return 0;
}
```

---

### 题解 14：题解：AT_arc155_c [ARC155C] Even Sum Triplet

- 作者：_xixi（UID 1126318）
- 发布时间：2025-05-24 13:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9fm0w8za

首先先判掉数字集不同和没有偶数的情况。考虑可以交换的情况只有一个偶数带两个奇数或三个偶数的情况，而且操作可逆。称前者为 $1$ 类操作，后者为 $2$ 类操作，偶数为 $a$，奇数为 $b$。

1. 两个序列中都存在 $1$ 类操作。

因为操作可逆，所以只要把两个序列操作成一样的就行了。

> 把那个 $1$ 操作的两个 $b$ 移到前面，变成 $b b a$，如果此时这两个 $b$ 前面是 $a$ 就继续把两个 $b$ 往前移，如果是 $b$ 就一直往前找找到形如 $a b b$ 的 $1$ 操作，然后继续重复把两个 $b$ 向前移。最后就能使最前面的两个是 $b$。
> 
> 显然 $a$ 能在两个 $b$ 中随意移动，且不改变 $b$ 的相对顺序，所以只要有一段有至少两个 $b$ 和有且仅有一个 $a$，就能把 $a$ 移到最前面。因为此时最前面是两个 $b$，所以归纳下去就能把序列变成形如 $a...ab...b$ 的样子。

> 现在要使 $b$ 能任意排列，于是考虑构造出一种 $b$ 的交换操作。
> 
> 可以把 $a$ 移动到要交换两个 $b$ 前面，并不改变前面 b 的相对顺序，然后把那两个 $b$ 交换即可，最后把 $a$ 移回原位。

> 现在要可以使 $a$ 任意排列，考虑再构造出一种 $a$ 的交换操作。显然 $a$ 的个数 $\ge 3$ 就能随便交换，否则就无法改变 $a$ 的相对顺序。

2. 有且仅有一个序列存在 $1$ 类操作。因为显然只要一开始有 $1$ 类操作，无论怎么操作都会存在 $1$ 类操作，所以不行。

3. 两个序列中都不存在 $1$ 类操作，也就是在任意三个位置中不能有两个 $b$。

> 如果有三个连续的 $b$，又因为这个序列中有 a，所以肯定会有 1 类操作，矛盾。
> 
> 也就是说任意三个位置中 $b$ 的数量 $\le 1$。

此时序列形如一串 $a$ 和一个 $b$ 交替出现。只需判断 $b$ 是否一一对应且每一串 $a$ 的数字集是否相等即可。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define fi first
#define se second
using namespace std;

const int maxn = 2e5 + 5;
int n, a[maxn], b[maxn], buk[maxn];

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    cin >> n; for(int i = 1; i <= n; i++) cin >> a[i]; for(int i = 1; i <= n; i++) cin >> b[i];
    for(int i = 1; i <= n; i++) buk[a[i]]++; for(int i = 1; i <= n; i++) buk[b[i]]--;
    for(int i = 1; i <= n; i++) if(buk[a[i]]) return cout << "No", 0;//看字符集是否相等
    int cnt = 0;
    for(int i = 1; i <= n; i++) cnt += (a[i] & 1 ^ 1);
    if(cnt >= 1){
        bool f = 0, f1 = 0;
        for(int i = 1; i < n - 1; i++){
            int x = 0;
            x += a[i] & 1;
            x += a[i + 1] & 1;
            x += a[i + 2] & 1;
            if(x == 2) f = 1;
        }
        for(int i = 1; i < n - 1; i++){
            int x = 0;
            x += b[i] & 1;
            x += b[i + 1] & 1;
            x += b[i + 2] & 1;
            if(x == 2) f1 = 1;
        }
        if(f && f1){//情况1
            if(cnt >= 3) return cout << "Yes", 0;
            int x; for(int i = n; i >= 1; i--) if(a[i] & 1 ^ 1) x = i;
            for(int i = 1; i <= n; i++){
                if((b[i] & 1 ^ 1) && b[i] != a[x]) return cout << "No", 0;
                else if((b[i] & 1 ^ 1)) break;
            }
            cout << "Yes";
            return 0;
        }
        //情况2和情况3
        for(int i = 1; i <= n; i++){
            if(a[i] & 1){
                if(a[i] != b[i]) return cout << "No", 0;
                continue;
            }
            int p = i; while(p < n && (a[p + 1] & 1 ^ 1)) p++;
            if(p - i + 1 < 3){
                for(int j = i; j <= p; j++) if(a[j] != b[j]) return cout << "No", 0;
            }else{
                for(int j = i; j <= p; j++) buk[a[j]]++;
                for(int j = i; j <= p; j++) buk[b[j]]--;
                for(int j = i; j <= p; j++) if(buk[a[j]]) return cout << "No", 0;
            }
            i = p;
        }
        cout << "Yes";
    }
    else{//特判没有偶数的情况
        for(int i = 1; i <= n; i++) if(a[i] != b[i]) return cout << "No", 0;
        cout << "Yes";
    }

    return 0;
}
```

---

### 题解 15：さよなら、全てのエヴァンゲリオン。

- 作者：冷却心（UID 431658）
- 发布时间：2025-11-13 14:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zethwaj7

宝宝分讨。

连续三个位置之和为偶数，要么没有奇数，要么恰有两个奇数。

如果任两个奇数中间都间隔至少两个偶数，那么显然无法操作到任何一个奇数，故奇数不能改变位置，只可以把相邻两个奇数之间的偶数任意重排，排序之后判断即可，注意特判相邻两个奇数之间只有两个偶数的情况，此时不能重排。

否则存在一对位置相邻的奇数可以重排邻近的三个位置，容易发现我们利用它可以在序列内任意移动，任意交换邻近的三个位置，所以我们可以任意重排奇数和偶数。特判整个序列只有两个偶数的情况，此时容易发现两个偶数之间不能交换相对顺序，因为我们只能通过直接的一次操作重排两个偶数，但是两个偶数一个奇数总和奇数不合法。

复杂度 1log。

```cpp
#include <bits/stdc++.h>
#define LL long long
#define ull unsigned long long
#define uint unsigned int
using namespace std;
const int N = 2e5 + 10;
int n, A[N], B[N];
int main() {
	freopen(".in", "r", stdin); freopen(".out", "w", stdout);
	ios::sync_with_stdio(false); cin.tie(0), cout.tie(0);
	int _ = 1;
	while (_ --) {
		cin >> n;
		for (int i = 1; i <= n; i ++) cin >> A[i];
		for (int i = 1; i <= n; i ++) cin >> B[i];
		bool flag = false;
		for (int i = 3; i <= n; i ++)
			flag |= ((A[i] + A[i - 1] + A[i - 2]) % 2 == 0 && ((A[i] & 1) || (A[i - 1] & 1) || (A[i - 2] & 1)));
		if (!flag) {
			bool Ans = true;
			vector<int> pos; pos.push_back(0);
			for (int i = 1; i <= n; i ++) if (A[i] % 2 == 1 || B[i] % 2 == 1) {
				if (A[i] != B[i]) Ans = false;
				pos.push_back(i);
			}
			pos.push_back(n + 1);
			if (Ans) {
				for (int i = 1; i < (int)pos.size(); i ++) if (pos[i] - pos[i - 1] > 3) {
					sort(A + pos[i - 1] + 1, A + pos[i]); sort(B + pos[i - 1] + 1, B + pos[i]);
				}
				for (int i = 1; i <= n; i ++) Ans &= (A[i] == B[i]);
			}
			cout << (Ans ? "Yes\n" : "No\n");
		} else {
			bool flag2 = false;
			for (int i = 3; i <= n; i ++)
				flag2 |= ((B[i] + B[i - 1] + B[i - 2]) % 2 == 0 && ((B[i] & 1) || (B[i - 1] & 1) || (B[i - 2] & 1)));
			if (!flag2) { cout << "No\n"; continue; }
			vector<int> vec1, vec2;
			for (int i = 1; i <= n; i ++) if (A[i] % 2 == 0) vec1.push_back(A[i]);
			for (int i = 1; i <= n; i ++) if (B[i] % 2 == 0) vec2.push_back(B[i]);
			sort(A + 1, A + 1 + n); sort(B + 1, B + 1 + n);
			for (int i = 1; i <= n; i ++) flag2 &= (A[i] == B[i]);
			if (vec1.size() == 2) flag2 &= (vec1[0] == vec2[0] && vec1[1] == vec2[1]);
			cout << (flag2 ? "Yes\n" : "No\n");
		}
	}
	return 0;
}
```

---

