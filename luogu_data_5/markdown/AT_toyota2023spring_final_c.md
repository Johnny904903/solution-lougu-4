# AT_toyota2023spring_final_c Count Dividing XOR

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_toyota2023spring_final_c

## 题目描述

给定整数 $L,R$。请计算满足以下条件的整数对 $(A,B)$ 的个数。

- $L \leq A < B \leq R$。
- $A$ 能被 $A \oplus B$ 整除。
- $B$ 能被 $A \oplus B$ 整除。

这里，$\oplus$ 表示按位异或（XOR）运算。

按位异或（XOR）运算的定义如下：对于非负整数 $A,B$，$A \oplus B$ 是将 $A$ 和 $B$ 的二进制表示中每一位进行异或操作得到的结果。对于每个 $2^k$ 位（$k \geq 0$），如果 $A$ 和 $B$ 的该位中只有一个为 $1$，则结果的该位为 $1$，否则为 $0$。

例如，$3 \oplus 5 = 6$（二进制表示为：$011 \oplus 101 = 110$）。
一般来说，$k$ 个非负整数 $p_1, p_2, p_3, \dots, p_k$ 的按位异或为 $(\dots((p_1 \oplus p_2) \oplus p_3) \oplus \dots \oplus p_k)$，并且可以证明其结果与顺序无关。

## 输入格式

输入从标准输入中给出，格式如下：

> $L$ $R$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 6
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
1 100
```

### 样例输出 #2

```text
124
```

### 样例输入 #3

```text
999000000 1000000000
```

### 样例输出 #3

```text
1726239
```

## 提示

## 限制条件

- $1 \leq L < R \leq 10^{18}$
- $R-L \leq 10^6$
- 输入的值均为整数

## 样例解释 1

$(A,B)=(4,5)$ 和 $(A,B)=(4,6)$ 满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：[TOYOTA 2023 Spring Final C] Count Dividing XOR 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2023-07-01 17:06
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/4sgf16br

神仙数学题，有数学竞赛那味了。

有一个重要结论：$A\oplus B=B-A$，这里 $\oplus$ 表示按位异或。证明如下：

$\because A\oplus B|A, A\oplus B|B,$

$\therefore A\oplus B|B-A\Rightarrow A\oplus B\le B-A,$

$\because A\oplus B\ge B-A,$

$\therefore A\oplus B=B-A.$

所以只用枚举 $A\oplus B$（即 $B-A$），然后枚举可能的 $A$ 即可。令 $D=R-L$，则时间复杂度 $O(D\log D)$。

放代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
main(){
  ios::sync_with_stdio(false);
  int l,r,c=0; cin>>l>>r;
  for(int i=1;i<=r-l;i++) // 枚举 A^B
    for(int j=(l+i-1)/i*i;i+j<=r;j+=i)
      c+=(j^i+j)==i; // 如果 j 和 i+j 的异或值为 i，那么这个答案就是合法的
  cout<<c<<endl;
  return 0;
}
```

---

### 题解 2：题解：AT_toyota2023spring_final_c Count Dividing XOR

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-21 06:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/35sgyl9e

发现 $L, R$ 都很大但 $R - L$ 很小，猜测答案和 $R - L$ 有关。

找性质：

$$A \oplus B | A, A \oplus B | B$$

所以有：

$$A \oplus B | B - A$$

因此：

$$A \oplus B \le B - A$$

而根据异或的定义，有：

$$A \oplus B \ge B - A$$

所以：

$$A \oplus B = B - A$$

到这里我们知道：$A \oplus B = B - A$ 是原命题的必要条件。因此我们只要枚举 $B - A$ 的值，然后枚举所有 $[L, R]$ 范围内它的倍数，判断一下相邻两个数的异或和是否是 $B - A$ 即可。

令 $n = R - L$，复杂度 $O(n \log n)$。

[code](https://atcoder.jp/contests/toyota2023spring-final/submissions/59996642)

---

### 题解 3：题解：AT_toyota2023spring_final_c Count Dividing XOR

- 作者：zhangjiahe__（UID 739120）
- 发布时间：2024-09-12 19:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3ww62ds3

数学好题。

# 思路：

发现 $R$ 值域很大，而 $R-L$ 却很小，考虑往 $R-L$ 方向分析，可以发现 $A \oplus B$ 在能整除 $A$ 和 $B$ 时有一些性质。

$A \oplus B$ 能整除 $A$ 和 $B$，所以也能整除 $B-A$，得 $A \oplus B \leq B-A$。而 $A \oplus B$  $\ge B-A$（根据定义，再怎么消除二进制重复位最多也只能从 $B$ 中消去一个 $A$），所以 $A \oplus B = B-A$，证毕。

枚举 $A \oplus B$ 和 $A$ 即可，时间复杂度 $\Theta((R-L) \log (R-L))$，显然可过，细节见注释。

注意开 long long! ~~不开见祖宗~~
```cpp
#include <bits/stdc++.h>
using namespace std;
long long l, r, ans;
int main()
{
    cin >> l >> r;
    for(long long i = 1; i <=  r-l; i++)  //异或(B-A)枚举
        for(long long j = (i+l-1)/i*i; j+i<=r;j+=i)
            ans += ((j^i+j)==i);//判断，j表示A，i+j表示B
    cout << ans;
}
```

---

### 题解 4：AT_toyota2023spring_final_c Count Dividing XOR

- 作者：Wilderness_（UID 816495）
- 发布时间：2024-12-05 22:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b5xekfsa

病了，写篇题解复活。

### 思路
根据题意，

$$\because A\oplus B\mid A, A\oplus B\mid B,A<B\\\therefore A\oplus B\le B-A\\\because A\oplus B\ge B-A\\\therefore A\oplus B=B-A$$

根据上述结论，以及题目中 $R-L\le 10^6$ 这一特别的条件，我们只需枚举 $A\oplus B$（范围在 $[1,R-L]$）和 $A$
（范围在 $[L,R]$）的值即可（枚举 $A\oplus B$ 和 $B$ 的值同理），时间复杂度为 $O((R-L)\log (R-L))$。

### Code:
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
inline ll read()
{
    ll x=0,f=1;
    char ch=getchar();
    while(!isdigit(ch))
	{
        if(ch=='-')f=-1;
        ch=getchar();
    }
    while(isdigit(ch))
	{
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
inline void write(ll x)
{
    if(x<0)
	{
        putchar('-');
        x=-x;
    }
    if(x>9)write(x/10);
    putchar(x%10+48);
    return;
}
int main()
{
	ll l=read(),r=read(),ans=0;
    for(ll del=1;del<=r-l;++del)
        for(ll a=((l-1)/del+1)*del;a+del<=r;a+=del)
            ans+=(a^(a+del))==del;
    write(ans);
	return 0;
}
```

---

### 题解 5：题解：AT_toyota2023spring_final_c Count Dividing XOR

- 作者：Bamboo_Day（UID 482452）
- 发布时间：2024-06-15 14:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fzgcgwvz

简单数学题

# 性质
zzy 曾说过：数学，先猜后证。

考虑寻找一个量与 $R-L$ 有关。

整体一共涉及三个量：$A,B,A\oplus B$。

很自然的想到枚举 $A\oplus B$。

## 证明
设 $A\oplus B = C$，则 $C$ 整除 $A$ 也整除 $B$，故 $C$ 也整除 $B-A$，则 $C \leq B-A$。

# 
所以枚举 $A\oplus B$ 和 $A$ 即可。
# Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int l,r,ans=0;
signed main() {
	cin >> l >> r;
	for(int i = 1; i <= r-l; i++){
		for(int j = (l+i-1) / i*i; i+j <= r; j += i){
			if((i^j)%i == 0 && (i^j) > j && (i^j) <= r){//用到一个性质，B^A^A=B , 注意限定 B 的范围
				ans++;
			}
        }
	}
	cout << ans;
	return 0;
}
```

---

### 题解 6：AT_toyota2023spring_final_c Count Dividing XOR

- 作者：Magus（UID 701460）
- 发布时间：2024-09-12 20:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fhrmt2a3

## 前言

非常好数学题！！

## 题解

有一个显然的结论是 $A \oplus B = B-A$。

证明：

根据题意，因为 $A \oplus B|A$ 且 $A \oplus B|B$，所以 $A \oplus B \leq B-A$。

因为 $A \oplus B \geq B-A$，$A \oplus B \leq B-A$，所以 $A \oplus B = B-A$。

证毕。

那么我们就枚举 $A \oplus B$ 和 $A$ 即可，需要注意的是运算符优先级。

## Code

```cpp
#include<bits/stdc++.h>
#define FastIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0)
#define int long long
#define I using
#define AK namespace
#define NOIP2024 std
I AK NOIP2024;
int n,m,x,y,ans;
signed main()
{
	FastIO;
	cin>>x>>y;
	for(int i=1;i<=abs(x-y);i++)
	{
		for(int j=(x+i-1)/i*i;i+j<=y;j+=i)
		{
			if((j^(i+j))==i)
			{
				ans++;
			}
		}
	}
	cout<<ans;
	return 0;
}

```

---

